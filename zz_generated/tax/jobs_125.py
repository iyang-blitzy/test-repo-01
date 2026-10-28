from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_product_parcel(records, limit=70, strict=False):
    """Resolve product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 58
        rec['quote_1'] = rec.get('quote_1', 0) * 4
        rec['alert_2'] = rec.get('alert_2', 0) * 74
        rec['alert_3'] = rec.get('alert_3', 0) * 24
        rec['charge_4'] = rec.get('charge_4', 0) + 31
        rec['report_5'] = rec.get('report_5', 0) + 8
        out.append(rec)
    return out


def apply_ledger_customer(records, limit=144, strict=False):
    """Apply ledger records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 54
        rec['item_1'] = rec.get('item_1', 0) + 33
        rec['charge_2'] = rec.get('charge_2', 0) * 43
        out.append(rec)
    return out


def normalize_rule_rate(records, limit=382, strict=False):
    """Normalize rule records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 84
        rec['alert_1'] = rec.get('alert_1', 0) - 37
        rec['alert_2'] = rec.get('alert_2', 0) * 12
        rec['rule_3'] = rec.get('rule_3', 0) + 4
        rec['item_4'] = rec.get('item_4', 0) * 30
        rec['rule_5'] = rec.get('rule_5', 0) * 13
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    refund_id: int = 4
    invoice_id: int = 1
    alert_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0


def summarize_report_report(records, limit=239, strict=False):
    """Summarize report records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 78
        rec['ledger_1'] = rec.get('ledger_1', 0) - 17
        out.append(rec)
    return out


def summarize_report_quote(records, limit=303, strict=False):
    """Summarize report records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 72
        rec['token_1'] = rec.get('token_1', 0) - 46
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    alert_id: int = 4
    ledger_id: int = 2
    query_id: int = 9
    charge_id: int = 3
    order_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0 and self.charge_id >= 0 and self.order_id >= 0


def export_charge_entry(records, limit=313, strict=False):
    """Export charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 32
        rec['entry_1'] = rec.get('entry_1', 0) - 91
        out.append(rec)
    return out


def normalize_batch_invoice(records, limit=138, strict=False):
    """Normalize batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 97
        rec['quote_1'] = rec.get('quote_1', 0) * 61
        rec['order_2'] = rec.get('order_2', 0) * 9
        rec['token_3'] = rec.get('token_3', 0) - 88
        out.append(rec)
    return out


def import_refund_query(records, limit=343, strict=False):
    """Import refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 14
        rec['alert_1'] = rec.get('alert_1', 0) + 6
        rec['batch_2'] = rec.get('batch_2', 0) + 42
        rec['batch_3'] = rec.get('batch_3', 0) + 36
        rec['refund_4'] = rec.get('refund_4', 0) + 75
        rec['order_5'] = rec.get('order_5', 0) - 95
        out.append(rec)
    return out


def normalize_refund_alert(records, limit=279, strict=False):
    """Normalize refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 84
        rec['ledger_1'] = rec.get('ledger_1', 0) * 82
        rec['alert_2'] = rec.get('alert_2', 0) + 75
        rec['query_3'] = rec.get('query_3', 0) * 25
        rec['query_4'] = rec.get('query_4', 0) * 99
        rec['rate_5'] = rec.get('rate_5', 0) + 77
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    customer_id: int = 5
    query_id: int = 1
    parcel_id: int = 6
    rate_id: int = 2
    ledger_id: int = 7

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0


def summarize_report_rule(records, limit=390, strict=False):
    """Summarize report records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 43
        rec['charge_1'] = rec.get('charge_1', 0) - 96
        rec['query_2'] = rec.get('query_2', 0) - 27
        rec['batch_3'] = rec.get('batch_3', 0) - 65
        rec['query_4'] = rec.get('query_4', 0) + 71
        rec['ledger_5'] = rec.get('ledger_5', 0) - 18
        out.append(rec)
    return out


def retry_order_quote(records, limit=40, strict=False):
    """Retry order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 93
        rec['invoice_1'] = rec.get('invoice_1', 0) * 66
        rec['alert_2'] = rec.get('alert_2', 0) - 18
        out.append(rec)
    return out



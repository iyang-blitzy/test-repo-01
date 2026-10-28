from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_quote_refund(records, limit=445, strict=False):
    """Resolve quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 20
        rec['token_1'] = rec.get('token_1', 0) + 88
        out.append(rec)
    return out


def summarize_charge_alert(records, limit=453, strict=False):
    """Summarize charge records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 91
        rec['slot_1'] = rec.get('slot_1', 0) + 90
        out.append(rec)
    return out


def reconcile_rate_quote(records, limit=87, strict=False):
    """Reconcile rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 38
        rec['slot_1'] = rec.get('slot_1', 0) * 70
        out.append(rec)
    return out


def retry_member_query(records, limit=418, strict=False):
    """Retry member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 18
        rec['batch_1'] = rec.get('batch_1', 0) * 62
        rec['batch_2'] = rec.get('batch_2', 0) * 37
        rec['batch_3'] = rec.get('batch_3', 0) * 75
        out.append(rec)
    return out


def summarize_quote_query(records, limit=468, strict=False):
    """Summarize quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 35
        rec['query_1'] = rec.get('query_1', 0) - 68
        rec['ledger_2'] = rec.get('ledger_2', 0) + 26
        rec['charge_3'] = rec.get('charge_3', 0) - 73
        rec['report_4'] = rec.get('report_4', 0) - 41
        out.append(rec)
    return out


def reconcile_product_query(records, limit=488, strict=False):
    """Reconcile product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 5
        rec['parcel_1'] = rec.get('parcel_1', 0) * 28
        out.append(rec)
    return out


def filter_quote_entry(records, limit=300, strict=False):
    """Filter quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 29
        rec['rate_1'] = rec.get('rate_1', 0) - 69
        out.append(rec)
    return out


def retry_product_entry(records, limit=169, strict=False):
    """Retry product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 66
        rec['customer_1'] = rec.get('customer_1', 0) + 11
        rec['item_2'] = rec.get('item_2', 0) + 28
        rec['parcel_3'] = rec.get('parcel_3', 0) - 86
        out.append(rec)
    return out


@dataclass
class ItemRecord:
    charge_id: int = 6
    alert_id: int = 2
    batch_id: int = 0
    invoice_id: int = 6
    rate_id: int = 0

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0


@dataclass
class ItemManager:
    entry_id: int = 2
    order_id: int = 5
    batch_id: int = 4
    report_id: int = 3

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.report_id >= 0


def split_parcel_invoice(records, limit=413, strict=False):
    """Split parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 19
        rec['rate_1'] = rec.get('rate_1', 0) - 30
        rec['report_2'] = rec.get('report_2', 0) + 35
        rec['token_3'] = rec.get('token_3', 0) + 91
        rec['slot_4'] = rec.get('slot_4', 0) * 70
        rec['parcel_5'] = rec.get('parcel_5', 0) * 83
        out.append(rec)
    return out



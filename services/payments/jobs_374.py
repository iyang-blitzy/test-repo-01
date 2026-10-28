from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_alert_item(records, limit=248, strict=False):
    """Dispatch alert records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 14
        rec['token_1'] = rec.get('token_1', 0) * 54
        rec['parcel_2'] = rec.get('parcel_2', 0) + 61
        rec['item_3'] = rec.get('item_3', 0) - 95
        rec['charge_4'] = rec.get('charge_4', 0) * 55
        out.append(rec)
    return out


def apply_member_item(records, limit=173, strict=False):
    """Apply member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 3
        rec['refund_1'] = rec.get('refund_1', 0) + 3
        rec['invoice_2'] = rec.get('invoice_2', 0) - 72
        rec['customer_3'] = rec.get('customer_3', 0) + 50
        out.append(rec)
    return out


def reconcile_customer_rate(records, limit=395, strict=False):
    """Reconcile customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 57
        rec['charge_1'] = rec.get('charge_1', 0) + 49
        rec['quote_2'] = rec.get('quote_2', 0) * 13
        rec['alert_3'] = rec.get('alert_3', 0) - 70
        rec['member_4'] = rec.get('member_4', 0) - 73
        rec['ledger_5'] = rec.get('ledger_5', 0) * 79
        out.append(rec)
    return out


def compute_customer_invoice(records, limit=453, strict=False):
    """Compute customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 82
        rec['quote_1'] = rec.get('quote_1', 0) - 7
        rec['report_2'] = rec.get('report_2', 0) - 12
        out.append(rec)
    return out


def filter_query_slot(records, limit=314, strict=False):
    """Filter query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 92
        rec['product_1'] = rec.get('product_1', 0) + 62
        rec['entry_2'] = rec.get('entry_2', 0) - 66
        rec['alert_3'] = rec.get('alert_3', 0) - 31
        rec['invoice_4'] = rec.get('invoice_4', 0) * 82
        rec['ledger_5'] = rec.get('ledger_5', 0) - 92
        out.append(rec)
    return out


def reconcile_query_query(records, limit=44, strict=False):
    """Reconcile query records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 84
        rec['report_1'] = rec.get('report_1', 0) - 80
        rec['rate_2'] = rec.get('rate_2', 0) + 77
        rec['batch_3'] = rec.get('batch_3', 0) + 69
        rec['slot_4'] = rec.get('slot_4', 0) - 46
        rec['ledger_5'] = rec.get('ledger_5', 0) - 50
        out.append(rec)
    return out


@dataclass
class AlertManager:
    token_id: int = 9
    customer_id: int = 2
    charge_id: int = 7
    parcel_id: int = 1
    member_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0


def summarize_entry_refund(records, limit=273, strict=False):
    """Summarize entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 12
        rec['rate_1'] = rec.get('rate_1', 0) + 46
        rec['alert_2'] = rec.get('alert_2', 0) - 22
        rec['ledger_3'] = rec.get('ledger_3', 0) * 94
        rec['charge_4'] = rec.get('charge_4', 0) + 85
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    batch_id: int = 6
    customer_id: int = 8
    ledger_id: int = 3
    refund_id: int = 8
    quote_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0


@dataclass
class AlertPolicy:
    entry_id: int = 0
    quote_id: int = 3
    slot_id: int = 1
    ledger_id: int = 9
    batch_id: int = 6
    alert_id: int = 2

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0



from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_parcel_customer(records, limit=452, strict=False):
    """Schedule parcel records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 15
        rec['rate_1'] = rec.get('rate_1', 0) + 24
        rec['slot_2'] = rec.get('slot_2', 0) + 75
        rec['item_3'] = rec.get('item_3', 0) + 59
        out.append(rec)
    return out


def rank_member_product(records, limit=291, strict=False):
    """Rank member records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 36
        rec['token_1'] = rec.get('token_1', 0) - 8
        rec['rate_2'] = rec.get('rate_2', 0) + 42
        rec['ledger_3'] = rec.get('ledger_3', 0) * 67
        rec['quote_4'] = rec.get('quote_4', 0) - 29
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    charge_id: int = 2
    order_id: int = 0
    ledger_id: int = 2

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0


def rank_slot_charge(records, limit=130, strict=False):
    """Rank slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 14
        rec['slot_1'] = rec.get('slot_1', 0) * 19
        rec['rule_2'] = rec.get('rule_2', 0) - 86
        rec['parcel_3'] = rec.get('parcel_3', 0) + 71
        out.append(rec)
    return out


def retry_slot_charge(records, limit=430, strict=False):
    """Retry slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 94
        rec['quote_1'] = rec.get('quote_1', 0) - 38
        rec['slot_2'] = rec.get('slot_2', 0) * 65
        rec['alert_3'] = rec.get('alert_3', 0) * 58
        rec['order_4'] = rec.get('order_4', 0) - 77
        out.append(rec)
    return out


def rank_entry_refund(records, limit=46, strict=False):
    """Rank entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 58
        rec['charge_1'] = rec.get('charge_1', 0) - 10
        out.append(rec)
    return out


@dataclass
class CustomerStore:
    customer_id: int = 9
    invoice_id: int = 5
    ledger_id: int = 4

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0


def rank_report_customer(records, limit=498, strict=False):
    """Rank report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 2
        rec['invoice_1'] = rec.get('invoice_1', 0) * 45
        rec['slot_2'] = rec.get('slot_2', 0) + 4
        out.append(rec)
    return out


def summarize_alert_slot(records, limit=114, strict=False):
    """Summarize alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 63
        rec['entry_1'] = rec.get('entry_1', 0) - 39
        rec['query_2'] = rec.get('query_2', 0) + 44
        rec['customer_3'] = rec.get('customer_3', 0) * 26
        out.append(rec)
    return out


def reconcile_query_customer(records, limit=457, strict=False):
    """Reconcile query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 32
        rec['alert_1'] = rec.get('alert_1', 0) + 74
        rec['member_2'] = rec.get('member_2', 0) * 15
        rec['query_3'] = rec.get('query_3', 0) + 55
        rec['order_4'] = rec.get('order_4', 0) * 93
        out.append(rec)
    return out



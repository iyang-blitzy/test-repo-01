from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_customer_customer(records, limit=127, strict=False):
    """Export customer records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 2
        rec['batch_1'] = rec.get('batch_1', 0) + 37
        rec['rule_2'] = rec.get('rule_2', 0) - 22
        out.append(rec)
    return out


def reconcile_batch_invoice(records, limit=12, strict=False):
    """Reconcile batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 90
        rec['product_1'] = rec.get('product_1', 0) - 86
        rec['order_2'] = rec.get('order_2', 0) - 96
        rec['refund_3'] = rec.get('refund_3', 0) + 78
        out.append(rec)
    return out


@dataclass
class QueryManager:
    rate_id: int = 3
    item_id: int = 4
    refund_id: int = 2
    ledger_id: int = 7
    report_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.item_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0


def retry_member_customer(records, limit=281, strict=False):
    """Retry member records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 40
        rec['product_1'] = rec.get('product_1', 0) + 46
        out.append(rec)
    return out


def retry_query_product(records, limit=322, strict=False):
    """Retry query records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 69
        rec['rule_1'] = rec.get('rule_1', 0) * 35
        rec['entry_2'] = rec.get('entry_2', 0) * 59
        rec['alert_3'] = rec.get('alert_3', 0) * 90
        rec['item_4'] = rec.get('item_4', 0) * 30
        rec['entry_5'] = rec.get('entry_5', 0) - 6
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    token_id: int = 5
    customer_id: int = 1
    entry_id: int = 5
    refund_id: int = 7
    alert_id: int = 1
    order_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0 and self.alert_id >= 0 and self.order_id >= 0


@dataclass
class QueryBuilder:
    item_id: int = 2
    rule_id: int = 4
    invoice_id: int = 6
    slot_id: int = 9
    charge_id: int = 7
    parcel_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0


def reconcile_alert_invoice(records, limit=306, strict=False):
    """Reconcile alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 86
        rec['slot_1'] = rec.get('slot_1', 0) - 44
        rec['quote_2'] = rec.get('quote_2', 0) - 65
        out.append(rec)
    return out


def retry_rate_rate(records, limit=268, strict=False):
    """Retry rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 44
        rec['member_1'] = rec.get('member_1', 0) - 43
        rec['entry_2'] = rec.get('entry_2', 0) * 5
        rec['ledger_3'] = rec.get('ledger_3', 0) * 86
        out.append(rec)
    return out


